"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_processSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessSourceNameUpdated
    target = ProcessTarget()
