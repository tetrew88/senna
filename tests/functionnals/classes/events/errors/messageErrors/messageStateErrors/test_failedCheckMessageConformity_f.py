"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageStateErrors.failedCheckMessageConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckMessageConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckMessageConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckMessageConformity
    target = MessageTarget()
