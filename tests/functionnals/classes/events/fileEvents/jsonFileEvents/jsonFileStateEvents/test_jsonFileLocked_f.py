"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileLocked
    target = JsonFileTarget()
