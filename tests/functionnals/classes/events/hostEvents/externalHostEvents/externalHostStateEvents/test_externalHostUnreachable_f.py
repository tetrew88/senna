"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostStateEvents.externalHostUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_externalHostUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ExternalHostUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ExternalHostUnreachable
    target = ExternalHostTarget()
