"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTimeToLiveResetted
    target = ElementManagerTarget()