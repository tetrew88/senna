"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.externalHostPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalHostPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalHostPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalHostPriorityError
    target = ExternalHostTarget()
