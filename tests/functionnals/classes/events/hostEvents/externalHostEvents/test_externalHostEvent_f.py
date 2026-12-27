"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostEvent
    target = ExternalHostTarget()
