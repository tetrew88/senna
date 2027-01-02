"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_interfaceTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InterfaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InterfaceTimeToLiveResetted
    target = InterfaceTarget()
