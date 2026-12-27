"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostLifeCycleEvents.externalHostLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLifeCycleEvent
    target = ExternalHostTarget()
