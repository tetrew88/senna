"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostLifeCycleEvent
    target = ExternalHostTarget()
