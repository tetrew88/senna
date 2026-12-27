"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTimeToLiveUpdated
    target = JsonFileTarget()
