"""extra import"""
import unittest

"""core imports"""
from classes.events.interfaceEvents.interfaceLifeCycleEvents.interfaceTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_interfaceTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InterfaceTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InterfaceTimeToLiveResetted
    target = InterfaceTarget()
