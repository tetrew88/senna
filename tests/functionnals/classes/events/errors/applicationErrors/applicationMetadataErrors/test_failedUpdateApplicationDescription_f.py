"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationDescription
    target = ApplicationTarget()
