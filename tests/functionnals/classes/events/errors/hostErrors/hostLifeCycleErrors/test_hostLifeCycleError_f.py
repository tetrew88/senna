"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostLifeCycleErrors.hostLifeCycleError import *
from tests.commons.commonTargetEventTests_f import *

class Test_hostLifeCycleError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HostLifeCycleError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HostLifeCycleError
    target = HostTarget()
