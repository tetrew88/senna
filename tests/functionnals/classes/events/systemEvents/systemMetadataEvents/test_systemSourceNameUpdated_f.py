"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemSourceNameUpdated
    target = SystemTarget()
