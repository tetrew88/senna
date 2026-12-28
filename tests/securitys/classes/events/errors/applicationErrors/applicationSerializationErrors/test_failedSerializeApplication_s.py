"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedSerializeApplication import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeApplication_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeApplication

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeApplication
    target = ApplicationTarget()
