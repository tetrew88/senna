"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostPriorityError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostPriorityError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostPriorityError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostPriorityError
    target = HostTarget()
