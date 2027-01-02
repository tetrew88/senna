"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personMetadataErrors.failedUpdatePersonIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdatePersonIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdatePersonIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdatePersonIdentity
    target = PersonTarget()
