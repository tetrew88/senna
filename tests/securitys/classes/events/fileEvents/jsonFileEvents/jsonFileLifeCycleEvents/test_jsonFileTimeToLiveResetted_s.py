"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTimeToLiveResetted
    target = JsonFileTarget()
