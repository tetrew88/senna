"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_classDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ClassDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ClassDescriptionUpdated
    target = MainClassTarget()
