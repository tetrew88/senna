"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostPriorityChanged
    target = ExternalHostTarget()
