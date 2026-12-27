"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassIdentityUpdated
    target = MainClassTarget()
