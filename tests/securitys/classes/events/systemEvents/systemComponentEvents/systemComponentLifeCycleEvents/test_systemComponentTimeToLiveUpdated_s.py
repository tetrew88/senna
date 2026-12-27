"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentLifeCycleEvents.systemComponentTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentTimeToLiveUpdated
    target = SystemComponentTarget()
