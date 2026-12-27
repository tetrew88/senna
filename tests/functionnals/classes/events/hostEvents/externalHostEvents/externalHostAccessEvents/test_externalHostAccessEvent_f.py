"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostAccessEvents.externalHostAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostAccessEvent
    target = ExternalHostTarget()
