"""extra import"""
import unittest

"""core imports"""
from classes.events.classEvents.classMetadataEvents.classSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_classSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ClassSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ClassSourceNameUpdated
    target = MainClassTarget()
