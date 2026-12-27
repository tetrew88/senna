"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedSerializeHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeHost
    target = HostTarget()
