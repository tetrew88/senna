"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileSaved
    target = JsonFileTarget()
