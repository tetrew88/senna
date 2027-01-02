"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTimeToLiveUpdated
    target = InterfaceTarget()
