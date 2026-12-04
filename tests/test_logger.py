import logging
from src.logger import setup_logger

def test_logger_creates_log_directory(tmp_path):
    log_file = tmp_path / "logs" / "application.log"

    logger = setup_logger(
        name="test_directory_logger",
        log_file=str(log_file),
    )

    logger.info("Teste de criação do diretório")

    assert log_file.parent.exists()
    assert log_file.exists()


def test_logger_writes_to_file(tmp_path):
    log_file = tmp_path / "application.log"

    logger = setup_logger(
        name="test_file_logger",
        log_file=str(log_file),
    )

    logger.info("Mensagem de teste")

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert "Mensagem de teste" in content


def test_logger_does_not_duplicate_handlers(tmp_path):
    log_file = tmp_path / "application.log"

    logger1 = setup_logger(
        name="test_duplicate_logger",
        log_file=str(log_file),
    )

    initial_handlers = len(logger1.handlers)

    logger2 = setup_logger(
        name="test_duplicate_logger",
        log_file=str(log_file),
    )

    assert logger1 is logger2
    assert len(logger2.handlers) == initial_handlers


def test_logger_records_info_level(tmp_path):
    log_file = tmp_path / "application.log"

    logger = setup_logger(
        name="test_level_logger",
        log_file=str(log_file),
    )

    logger.info("Informação registrada")

    for handler in logger.handlers:
        handler.flush()

    content = log_file.read_text(encoding="utf-8")

    assert "INFO" in content
    assert "Informação registrada" in content
