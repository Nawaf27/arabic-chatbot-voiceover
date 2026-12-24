"""Tests with fake speech, LLM and audio modules, so they need no key, microphone or internet."""
import importlib
import sys
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))


@pytest.fixture
def bot(monkeypatch):
    for name in ("sounddevice", "whisper", "RealtimeTTS", "cohere"):
        monkeypatch.setitem(sys.modules, name, MagicMock())
    monkeypatch.setitem(sys.modules, "dotenv", MagicMock())
    for name in ("main", "llm_response", "speech_to_text", "text_to_speech"):
        monkeypatch.delitem(sys.modules, name, raising=False)
    monkeypatch.setenv("COHERE_API_KEY", "test")
    return importlib.import_module("main")


def set_heard(text):
    sys.modules["whisper"].load_model.return_value.transcribe.return_value = {"text": text}


def fake_chat(reply):
    chat = sys.modules["cohere"].ClientV2.return_value.chat
    chat.return_value = SimpleNamespace(message=SimpleNamespace(content=[SimpleNamespace(text=reply)]))
    return chat


def test_second_question_includes_the_first_turn(bot):
    chat = fake_chat("الرياض")
    history = []
    set_heard(" ما عاصمة السعودية؟ ")
    assert bot.answer("audio", history) == ("ما عاصمة السعودية؟", "الرياض")

    set_heard("وكم عدد سكانها؟")
    bot.answer("audio", history)
    sent = [m["content"] for m in chat.call_args.kwargs["messages"]]
    assert sent[1:] == ["ما عاصمة السعودية؟", "الرياض", "وكم عدد سكانها؟"]


def test_silence_does_not_call_the_llm(bot):
    chat = fake_chat("x")
    set_heard("  ")
    history = []
    assert bot.answer("audio", history) == ("", "")
    assert not chat.called and history == []


def test_history_is_limited(bot):
    chat = fake_chat("x")
    set_heard("سؤال")
    history = []
    for _ in range(20):
        bot.answer("audio", history)
    messages = chat.call_args.kwargs["messages"]
    assert len(messages) == 12  # system + 10 history + question
    assert messages[1]["role"] == "user"


def test_missing_key_gives_a_clear_message(bot, monkeypatch):
    monkeypatch.delenv("COHERE_API_KEY")
    set_heard("مرحبا")
    with pytest.raises(RuntimeError, match="COHERE_API_KEY"):
        bot.answer("audio", [])


def test_failed_turn_does_not_end_the_conversation(bot, monkeypatch, capsys):
    set_heard("مرحبا")
    fake_chat("أهلاً")
    sys.modules["sounddevice"].rec.side_effect = [OSError("no microphone"), MagicMock()]
    answers = iter(["", "", "q"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    monkeypatch.setattr(sys, "argv", ["main.py", "--no-voice"])
    bot.main()
    out = capsys.readouterr().out
    assert "no microphone" in out and "Bot: أهلاً" in out
