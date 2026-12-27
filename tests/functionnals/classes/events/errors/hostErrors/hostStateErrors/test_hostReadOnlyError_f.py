"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStateErrors.hostReadOnlyError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostReadOnlyError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostReadOnlyError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostReadOnlyError
    target = HostTarget()
