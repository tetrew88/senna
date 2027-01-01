"""extra import"""
import unittest
from datetime import datetime

"""core imports"""
from classes.graphics.elements.inputs.curve import *
from tests.commons.commonElementTests_u import *
from tests.commons.testHelpers.testMeasureHistories import create_points

class Test_curve_u(CommonElementTests_u, unittest.TestCase):
    """
        testing class of the Curve

            heritage:
                CommonElementTests_u

            test list (in addition to the inherited tests):
                value marks
                hours and dates
                number text
                show history
                period
                chosen point
                text of a point
                place of the curve
                holes
                marks which have no place
                without point
                receive change
    """

    coreClass = Curve
    values = {"curvePoints": create_points(20, 22, 21, pointDuration=600, startTime=1800000000), "curveStart": 1799999000, "curveEnd": 1800002000.5, "curvePointDuration": 600, "curveUnit": "°C", "curveColor": "secondAccent"}
    badValues = {"curvePoints": [5, "a", [5], [{"time": 1}]], "curveStart": ["1", None, True, -1, float("nan")], "curveEnd": ["1", None, True, -1, float("inf")], "curvePointDuration": [0, 1.5, None, "1"], "curveUnit": [1, None], "curveColor": [None, 5]}

    def get_texts(self, marks: list):
        return [text for value, text in marks]

    def test_value_marks(self):
        awaited = {
            (19.2, 21.7): ["19", "20", "21", "22"],
            (0, 1): ["0.0", "0.2", "0.4", "0.6", "0.8", "1.0"],
            (-4, 6): ["-4", "-2", "0", "2", "4", "6"],
            (-0.03, 0.01): ["-0.03", "-0.02", "-0.01", "0.00", "0.01"],
            (3, 998): ["0", "200", "400", "600", "800", "1000"],
            # a measure which never changes
            (20, 20): ["19.0", "19.5", "20.0", "20.5", "21.0"],
            (0, 0): ["-1.0", "-0.5", "0.0", "0.5", "1.0"]
        }

        for limits, texts in awaited.items():
            assert self.get_texts(Curve.get_value_marks(*limits)) == texts, limits

        # never too many lines, and all the values are between the first and the last ones
        for minimum in [-1234.5, -0.07, 0, 0.001, 18.3, 1013.2]:
            for difference in [0, 0.0001, 0.03, 0.5, 1, 7.3, 99, 100, 12345]:
                marks = Curve.get_value_marks(minimum, minimum + difference)
                assert 2 <= len(marks) <= CURVE_MAX_LINES, (minimum, difference)
                assert marks[0][0] <= minimum + 0.00001 and marks[-1][0] >= minimum + difference - 0.00001, (minimum, difference)

    def test_hours_and_dates(self):
        start = datetime(2026, 12, 30, 18, 20)
        awaited = {
            1 / 24: ["18:30", "18:45", "19:00", "19:15"],
            1: ["20:00", "00:00", "04:00", "08:00", "12:00", "16:00"],
            7: ["31/12", "01/01", "02/01", "03/01", "04/01", "05/01", "06/01"],
            30: ["04/01", "09/01", "14/01", "19/01", "24/01", "29/01"],
            365: ["01/2027", "03/2027", "05/2027", "07/2027", "09/2027", "11/2027"],
            731: ["01/2027", "07/2027", "01/2028", "07/2028"],
            7300: ["01/2028", "01/2031", "01/2034", "01/2037", "01/2040", "01/2043", "01/2046"]
        }

        for days, texts in awaited.items():
            marks = Curve.get_date_marks(start.timestamp(), start.timestamp() + days * 86400)
            assert self.get_texts(marks) == texts, days
            assert all(start.timestamp() <= time <= start.timestamp() + days * 86400 for time, text in marks)

        # out of the calendar
        for times in [(0, 10 ** 15), (10 ** 30, 10 ** 31)]:
            assert Curve.get_date_marks(*times) == []

    def test_number_text(self):
        texts = {20: "20", 20.5: "20.5", 20.456: "20.46", -0.001: "0", 100: "100", 0: "0"}
        assert [Curve.get_number_text(value) for value in texts] == list(texts.values())

    def test_show_history(self):
        history = MeasureHistory(measureHistoryPoints=create_points(1, 2, pointDuration=300), measureHistoryUnit="%")
        assert self.instance.show_history(history) == True
        assert (self.instance.curvePoints, self.instance.curveUnit, self.instance.curvePointDuration, self.instance.curveStart, self.instance.curveEnd) == (history.measureHistoryPoints, "%", 300, 0, 0)
        assert self.instance.show_history(history, 100, 900) == True
        assert self.instance.get_period() == (100, 900)

        for values in [(None,), (history, -1), (history, 0, "1")]:
            assert self.instance.show_history(*values) == False

        assert self.coreClass().show_history(history) == False

    def test_period(self):
        self.instance.update({"curvePoints": create_points(1, 2, 3, startTime=900), "curvePointDuration": 300, "curveStart": 0, "curveEnd": 0})
        assert self.instance.get_period() == (900, 1800)
        # the points are drawn in the middle of their duration, and a point in progress stops at the end
        assert [self.instance.get_point_time(point) for point in self.instance.get_visible_points()] == [1050, 1350, 1650]
        self.instance.update({"curveStart": 1100, "curveEnd": 1550})
        assert [self.instance.get_point_time(point) for point in self.instance.get_visible_points()] == [1350, 1550]
        self.instance.update({"curveStart": 2000})
        assert (self.instance.get_period(), self.instance.get_visible_points()) == (None, [])

    def test_chosen_point(self):
        received = []
        self.instance.set_change_method(received.append)
        points = self.instance.curvePoints
        assert (self.instance.get_chosen_point(), self.instance.get_change_value()) == (None, 0)
        assert self.instance.choose_time(points[1]["time"] + 250) == self.instance.choose_time(points[1]["time"] + 400) == True
        # the finger stays on the same point: only one change
        assert (self.instance.get_chosen_point(), received) == (points[1], [points[1]["time"]])
        assert self.instance.choose_time("1") == self.coreClass().choose_time(1) == False

        # the new measures do not have this point anymore
        self.instance.curvePoints = points[2:]
        assert self.instance.get_chosen_point() is None
        self.instance.curvePoints = []
        assert self.instance.choose_time(1) == False

    def test_text_of_a_point(self):
        time = datetime(2027, 1, 1, 9, 15).timestamp()
        point = {"time": time, "value": 21.456, "minimum": 21, "maximum": 22}
        assert self.instance.get_point_text(point) == "21.46 °C (21 - 22)  01/01/2027 09:15"
        self.instance.update({"curvePointDuration": 86400, "curveUnit": ""})
        assert self.instance.get_point_text({**point, "minimum": 21.456, "maximum": 21.456}) == "21.46  01/01/2027"
        assert self.instance.get_point_text({**point, "time": 10 ** 30}) == "21.46 (21 - 22)"

    def test_place_of_the_curve(self):
        self.instance.place_parts(400, 200)
        part = self.instance.get_part("curve")
        left, top, width, height = part.elementArea
        assert 0 < left < 100 and top > 0 and left + width < 400 and top + height < 200
        assert (len(part.partLines), len(part.partLines[0]), len(part.partAreas[0]), part.partColor) == (1, 3, 6, "secondAccent")
        assert part.partLines[0][1][1] < part.partLines[0][0][1]
        assert [self.instance.get_part(name).elementIsVisible for name in ["line0", "value0", "message", "cursor", "chosen"]] == [True, True, False, False, False]

        # the chosen point, its text stays in the element
        for number in [0, 2]:
            self.instance.choose_time(self.instance.curvePoints[number]["time"])
            self.instance.place_parts(300, 200)
            assert self.instance.get_part("point").elementIsVisible == True
            textLeft, textTop, textWidth, textHeight = self.instance.get_part("chosen").elementArea
            assert textLeft >= 0 and textLeft + textWidth <= 300

    def test_holes(self):
        self.instance.update({"curvePoints": create_points(1, 2, None, None, None, 5, pointDuration=600, startTime=1799999400), "curveEnd": 1800003600})
        self.instance.place_parts(400, 200)
        assert [len(line) for line in self.instance.get_part("curve").partLines] == [2, 1]

    def test_marks_which_have_no_place(self):
        for width, height in [(400, 200), (60, 60), (1, 1), (0, 0)]:
            self.instance.place_parts(width, height)
            dates = [self.instance.get_part(f"date{number}").elementArea for number in range(CURVE_MAX_DATES) if self.instance.get_part(f"date{number}").elementIsVisible]
            assert all(first[0] + first[2] < second[0] for first, second in zip(dates, dates[1:]))

        self.instance.place_parts(400, 60)
        visibleCount = len([number for number in range(CURVE_MAX_LINES) if self.instance.get_part(f"value{number}").elementIsVisible])
        self.instance.place_parts(400, 300)
        assert visibleCount < len([number for number in range(CURVE_MAX_LINES) if self.instance.get_part(f"value{number}").elementIsVisible])

    def test_without_point(self):
        self.instance.update({"curvePoints": [], "inputText": "no measure"})
        self.instance.place_parts(400, 200)
        assert [name for name, part in self.instance.get_parts().items() if part.elementIsVisible] == ["message"]
        assert self.instance.get_part("message").partText == "no measure"
        # the finger finds nothing
        self.instance.choose_point((100, 100))
        assert self.instance.get_chosen_point() is None

    def test_receive_change(self):
        time = self.instance.curvePoints[2]["time"]
        assert self.instance.receive_change(time) == True
        assert self.instance.get_change_value() == time
        assert self.instance.receive_change("1") == False
        # no place for the curve: the finger chooses nothing
        self.instance.place_parts(0, 0)
        self.instance.choose_point((0, 0))
        assert self.instance.get_change_value() == time
