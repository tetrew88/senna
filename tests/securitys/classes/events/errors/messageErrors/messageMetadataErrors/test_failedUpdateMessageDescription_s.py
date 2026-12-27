"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageDescription
    target = MessageTarget()
