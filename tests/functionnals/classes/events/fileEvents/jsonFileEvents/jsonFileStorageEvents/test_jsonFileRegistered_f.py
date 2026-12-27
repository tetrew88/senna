"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStorageEvents.jsonFileRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileRegistered
    target = JsonFileTarget()
