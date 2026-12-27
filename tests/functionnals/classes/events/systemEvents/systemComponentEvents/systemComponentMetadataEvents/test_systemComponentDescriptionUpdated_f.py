"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentDescriptionUpdated
    target = SystemComponentTarget()
