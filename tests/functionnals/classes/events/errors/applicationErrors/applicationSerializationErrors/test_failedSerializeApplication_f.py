"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedSerializeApplication import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeApplication_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeApplication

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeApplication
    target = ApplicationTarget()
