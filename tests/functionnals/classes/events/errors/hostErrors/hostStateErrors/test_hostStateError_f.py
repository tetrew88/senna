"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostStateError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostStateError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostStateError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostStateError
    target = HostTarget()
