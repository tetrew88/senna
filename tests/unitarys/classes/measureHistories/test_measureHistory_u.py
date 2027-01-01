"""extra import"""
import unittest

"""core imports"""
from classes.measureHistories.measureHistory import *
from tests.commons.commonClassTests_u import *
from tests.commons.testHelpers.testMeasureHistories import create_points

class Test_measureHistory_u(CommonClassTests_u, unittest.TestCase):
    """
        testing class of the MeasureHistory

            heritage:
                CommonClassTests_u

            test list (in addition to the inherited tests):
                creation
                attributes
                points
                calculations
                sections
                update
                from_dict
    """

    coreClass = MeasureHistory

    def setUp(self):
        self.instance = MeasureHistory(measureHistoryType="temperature", measureHistoryUnit="°C", measureHistorySourceId="sensorId", measureHistorySourceName="sensor", measureHistoryPlaceId="roomId", measureHistoryPoints=create_points(20, 22), id=1, readOnly=False)

    def test_creation(self):
        history = MeasureHistory()
        assert (history.measureHistoryType, history.measureHistoryUnit, history.measureHistorySourceId, history.measureHistorySourceName, history.measureHistoryPlaceId, history.measureHistoryPointDuration, history.measureHistoryPoints) == ("", "", "", "", "", MEASURE_HISTORY_POINT_DURATION, [])
        assert (history.isConform, self.instance.isConform, self.instance.measureHistoryPointsCount) == (True, True, 2)
        assert MeasureHistory.get_hidden_attributes_names() == ["measureHistoryPoints"]

        for text in ["measureHistoryType: temperature", "measureHistoryPoints: 2"]:
            assert text in str(self.instance)

        self.instance._measureHistoryType = 1
        assert (str(self.instance), self.instance.to_dict()) == (NOT_CONFORM_TEXT, {})

    def test_attributes(self):
        badTexts = [1, None, "x" * 101, "two\nlines"]
        values = {
            "measureHistoryType": (["humidity", ""], badTexts),
            "measureHistoryUnit": (["%", ""], badTexts),
            "measureHistorySourceId": (["new", ""], badTexts),
            "measureHistorySourceName": (["Capteur du salon", "x" * 100], badTexts),
            "measureHistoryPlaceId": (["new", ""], badTexts),
            "measureHistoryPointDuration": ([1, 86400], [0, -1, True, 1.5, "1", None]),
            "measureHistoryPoints": ([[], create_points(1, 2.5)], ["points", 5, [1], [{"time": 0}]])
        }

        for name, (goodValues, badValues) in values.items():
            for value in goodValues:
                setattr(self.instance, name, value)
                assert getattr(self.instance, name) == getattr(MeasureHistory(**{name: value}), name) == value

            for value in badValues:
                with self.assertRaises(TypeError):
                    setattr(self.instance, name, value)
                # None: no point given
                with self.assertRaises(TypeError):
                    MeasureHistory(**{name: value})

            with self.assertRaises(PermissionError):
                setattr(MeasureHistory(), name, goodValues[0])

            backup = getattr(self.instance, name)
            setattr(self.instance, f"_{name}", badValues[0])
            assert self.instance.isConform == False, name
            setattr(self.instance, f"_{name}", backup)

        with self.assertRaises(PermissionError):
            self.instance.measureHistoryPointsCount = 1

    def test_points(self):
        # the list given stays the one of the caller
        points = create_points(1)
        history = MeasureHistory(measureHistoryPoints=points, readOnly=False)
        points.append(points[0])
        history.measureHistoryPoints.append(points[0])
        assert history.measureHistoryPointsCount == 1

        # the oldest first, never two at the same time
        for badPoints in [create_points(1, 2)[::-1], create_points(1) * 2]:
            assert MeasureHistory.check_points_conformity(badPoints) == False

        for name in ["time", "value", "minimum", "maximum"]:
            for value in [None, "1", True, float("nan"), float("inf")]:
                assert MeasureHistory.check_points_conformity([{**create_points(1)[0], name: value}]) == False

    def test_calculations(self):
        assert (self.instance.get_minimum(), self.instance.get_maximum(), self.instance.get_average()) == (19, 23, 21)
        assert self.instance.get_last_point() == create_points(20, 22)[1]
        history = MeasureHistory()
        assert history.get_minimum() is history.get_maximum() is history.get_average() is history.get_last_point() is None

        # a change of the point received does not change the history
        self.instance.get_last_point()["value"] = 50
        assert self.instance.get_last_point()["value"] == 22

    def test_sections(self):
        self.instance.measureHistoryPoints = create_points(1, 2, None, 4, None, None, 7)
        assert [[point["value"] for point in section] for section in self.instance.get_sections()] == [[1, 2, 4], [7]]
        assert MeasureHistory().get_sections() == []

    def test_update(self):
        assert self.instance.update({"measureHistoryUnit": "°F", "description": "new", "unknown": 1}) == True
        assert (self.instance.measureHistoryUnit, self.instance.description) == ("°F", "new")
        assert self.instance.update({"unknown": 1}) == self.instance.update(1) == MeasureHistory().update({"measureHistoryUnit": "°F"}) == False

    def test_from_dict(self):
        history = MeasureHistory(readOnly=False)
        assert history.from_dict(self.instance.to_dict()) == True
        assert history == self.instance

        # a bad data: nothing changes
        content = str(history)

        for data in [{**self.instance.to_dict(), "measureHistoryPoints": 1}, {**self.instance.to_dict(), "tags": 1}, {}, 1]:
            assert history.from_dict(data) == False
            assert str(history) == content

        assert MeasureHistory().from_dict(self.instance.to_dict()) == False
