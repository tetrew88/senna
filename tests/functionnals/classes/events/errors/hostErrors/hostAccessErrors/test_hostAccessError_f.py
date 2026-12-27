"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostAccessErrors.hostAccessError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostAccessError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostAccessError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostAccessError
    target = HostTarget()
