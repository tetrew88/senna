"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostActiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostActiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostActiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostActiveError
    target = HostTarget()
