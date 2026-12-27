"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostInactiveError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostInactiveError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostInactiveError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostInactiveError
    target = HostTarget()
