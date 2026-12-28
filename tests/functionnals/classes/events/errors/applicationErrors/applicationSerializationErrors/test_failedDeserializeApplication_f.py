"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedDeserializeApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeApplication
    target = ApplicationTarget()
