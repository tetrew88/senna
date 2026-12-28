"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_applicationNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ApplicationNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ApplicationNotConform
    target = ApplicationTarget()
