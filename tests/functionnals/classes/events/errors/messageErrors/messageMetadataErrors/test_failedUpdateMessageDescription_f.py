"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageDescription
    target = MessageTarget()
