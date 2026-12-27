"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemDescriptionUpdated
    target = SystemTarget()
