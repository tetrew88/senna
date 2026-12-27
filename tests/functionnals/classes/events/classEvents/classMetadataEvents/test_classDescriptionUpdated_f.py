"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassDescriptionUpdated
    target = MainClassTarget()
