"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostStateEvent
    target = ExternalHostTarget()
