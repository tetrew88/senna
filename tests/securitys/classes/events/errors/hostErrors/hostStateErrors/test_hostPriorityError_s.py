"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostPriorityError import *
from tests.commons.commonTargetEventTests_s import *

class Test_hostPriorityError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HostPriorityError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HostPriorityError
    target = HostTarget()
