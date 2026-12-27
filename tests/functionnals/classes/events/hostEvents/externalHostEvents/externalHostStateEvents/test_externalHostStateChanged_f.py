"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostStateChanged
    target = ExternalHostTarget()
