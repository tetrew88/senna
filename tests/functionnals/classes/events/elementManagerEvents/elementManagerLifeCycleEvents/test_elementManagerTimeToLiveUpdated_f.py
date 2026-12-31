"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerTimeToLiveUpdated
    target = ElementManagerTarget()