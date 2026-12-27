"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileChecksumComputed
    target = JsonFileTarget()
