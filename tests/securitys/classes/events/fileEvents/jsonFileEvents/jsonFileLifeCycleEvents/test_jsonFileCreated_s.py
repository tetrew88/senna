"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileCreated
    target = JsonFileTarget()
