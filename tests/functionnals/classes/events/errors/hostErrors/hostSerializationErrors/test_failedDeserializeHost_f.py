"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostSerializationErrors.failedDeserializeHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeHost
    target = HostTarget()
