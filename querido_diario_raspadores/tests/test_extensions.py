from unittest.mock import MagicMock

import pytest

from gazette.extensions import ZeroItemsAlertExtension


@pytest.fixture
def stats():
    return MagicMock()


@pytest.fixture
def spider():
    spider = MagicMock()
    spider.name = "test_spider"
    spider.TERRITORY_ID = "12345"
    spider.start_date = "2023-01-01"
    spider.end_date = "2023-01-02"
    return spider


def test_zero_items_alert_with_zero_items(stats, spider):
    stats.get_value.return_value = 0
    extension = ZeroItemsAlertExtension(stats)

    extension.spider_closed(spider, reason="finished")

    stats.set_value.assert_called_once_with("qd/zero_items_alert", 1)
    spider.logger.warning.assert_called_once()
    args, _ = spider.logger.warning.call_args
    assert "test_spider" in args[0]
    assert "12345" in args[0]
    assert "2023-01-01" in args[0]
    assert "2023-01-02" in args[0]


def test_zero_items_alert_with_items(stats, spider):
    stats.get_value.return_value = 10
    extension = ZeroItemsAlertExtension(stats)

    extension.spider_closed(spider, reason="finished")

    stats.set_value.assert_not_called()
    spider.logger.warning.assert_not_called()


def test_zero_items_alert_with_shutdown(stats, spider):
    stats.get_value.return_value = 0
    extension = ZeroItemsAlertExtension(stats)

    extension.spider_closed(spider, reason="shutdown")

    stats.set_value.assert_not_called()
    spider.logger.warning.assert_not_called()
