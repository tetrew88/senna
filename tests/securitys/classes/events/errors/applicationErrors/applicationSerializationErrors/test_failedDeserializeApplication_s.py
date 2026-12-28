"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedDeserializeApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeApplication
    target = ApplicationTarget()
