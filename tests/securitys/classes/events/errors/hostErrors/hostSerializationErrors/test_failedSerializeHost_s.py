"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedSerializeHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeHost
    target = HostTarget()
