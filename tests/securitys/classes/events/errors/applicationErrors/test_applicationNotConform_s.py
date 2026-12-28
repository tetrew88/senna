"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_applicationNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ApplicationNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ApplicationNotConform
    target = ApplicationTarget()
