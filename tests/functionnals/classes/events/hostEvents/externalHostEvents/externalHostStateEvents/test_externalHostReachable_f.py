"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostReachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostReachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostReachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostReachable
    target = ExternalHostTarget()
