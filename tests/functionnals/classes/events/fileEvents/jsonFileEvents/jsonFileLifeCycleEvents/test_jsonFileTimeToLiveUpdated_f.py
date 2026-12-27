"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTimeToLiveUpdated
    target = JsonFileTarget()
