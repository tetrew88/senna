"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostLocked import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostLocked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostLocked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostLocked
    target = ExternalHostTarget()
