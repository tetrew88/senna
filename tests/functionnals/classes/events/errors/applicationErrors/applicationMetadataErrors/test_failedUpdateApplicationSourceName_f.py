"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationMetadataErrors.failedUpdateApplicationSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateApplicationSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateApplicationSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateApplicationSourceName
    target = ApplicationTarget()
