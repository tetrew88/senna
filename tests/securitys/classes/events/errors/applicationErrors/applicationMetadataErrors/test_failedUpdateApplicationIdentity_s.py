"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateApplicationIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateApplicationIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateApplicationIdentity
    target = ApplicationTarget()
