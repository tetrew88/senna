"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileRead import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileRead_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileRead

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileRead
    target = JsonFileTarget()
