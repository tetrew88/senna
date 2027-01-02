"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTimeToLiveUpdated
    target = InterfaceTarget()
