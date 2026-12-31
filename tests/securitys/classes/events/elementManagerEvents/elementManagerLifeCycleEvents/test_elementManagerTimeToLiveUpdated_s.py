"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerTimeToLiveUpdated
    target = ElementManagerTarget()