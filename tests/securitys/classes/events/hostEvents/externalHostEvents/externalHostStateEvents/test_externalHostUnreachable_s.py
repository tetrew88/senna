"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostUnreachable
    target = ExternalHostTarget()
