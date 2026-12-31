"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTimeToLiveResetted
    target = ElementManagerTarget()