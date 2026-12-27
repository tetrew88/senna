"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedDeserializeHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeHost
    target = HostTarget()
