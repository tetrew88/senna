"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessDescriptionUpdated
    target = ProcessTarget()
