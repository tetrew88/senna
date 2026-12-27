"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedCheckMessageConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckMessageConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckMessageConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckMessageConformity
    target = MessageTarget()
